# claude-boost

**Eight slash commands for [Claude Code](https://claude.com/claude-code) that make the model do the deep, structured
work you would not think to ask for in a one-line prompt, benchmarked blind against what you would actually type.**

You type two words; the model gets a full working method:

- **`/boost:hostile-critique`** reviews a plan as a hostile reviewer: every flaw with a fix ready to paste, every
  number, limit and date checked by arithmetic.
- **`/boost:wow-boost <question>`** turns a rough question into a full brief (goal, constraints, what to measure
  first, honesty tags), shows it to you, measures the facts from your files, then answers.
- **`/boost:moonshot`** asks for the most ambitious version of the thing: unlimited resources, twelve months.
- Five more for the rest of a project's life: a moonshot that keeps your settled decisions, the 10x alternative,
  the leanest build of a chosen plan, the whole classes of risk you are not asking about, and `which` to pick the
  right one. [All eight below.](#the-commands)

Only `which` is loaded into the model's context; the other seven cost nothing until you type them.

**Do they actually help?** In blind tests against the plain sentence you would otherwise type ("Critique this plan
before I accept it"), the three commands above won on public subjects that anyone can rerun from [`bench/`](bench/),
and a second judge from another vendor (Gemini) agreed with the Claude judges on 29 of 30 decided pairs. Why they
help, plainly: mostly because they make the model thorough, which a one-line ask does not; a plain ask told to "be
thorough, about 1,500 words" closes most of that gap, except for moonshot's depth. [Details below](#why-they-help),
everything in [BENCHMARKS.md](BENCHMARKS.md).

**Best first try:** `/boost:hostile-critique` on any plan you are about to commit to.

## Install

In Claude Code:

```
/plugin marketplace add Przemotar/claude-boost
/plugin install boost@claude-boost
```

Then start a prompt with a command's full name:

```
/boost:hostile-critique docs/launch-plan.md
```

Plugin commands are namespaced, so type `/boost:wow-boost`, not `/wow-boost`. Every command takes an optional
argument; without one it works on what is already in the conversation. You can also ask "which boost fits now?" and
Claude will recommend one. Remove the plugin from a terminal with `claude plugin uninstall boost@claude-boost`.

## What it looks like

A three-line launch plan, then `/boost:hostile-critique`:

> Plan: ship the v2 landing page in 3 sprints of 2 weeks starting Monday 2026-11-23, launch on 2026-12-28; the hero
> text must stay under 120 characters: "Rename thousands of photos by their real capture date in one click, on Windows
> and macOS, with an undo that always works."

The answer (unedited, shortened; [full answer](examples/hostile-critique.md)):

> The plan fails its own numbers twice: the hero text is over its limit, and the launch date falls a week before the
> third sprint ends.
>
> | Item | Plan says | What came out | Verdict |
> |---|---|---|---|
> | Launch date | 2026-12-28 | Monday, exactly 35 days (5 weeks) after the start, which is day 1 of sprint 3's second week | **Fails** |
> | Hero length | under 120 characters (max 119) | 100 letters and punctuation + 21 spaces = **121** | **Fails by 2** |
>
> 1. **Launch comes before the work ends.** Three full sprints allow a launch no earlier than Monday 2027-01-04.
>    - **Fix if 12-28 is fixed:** "Sprints 1 and 2 as planned; sprint 3 is a 4-day hardening sprint, Mon 12-21 to
>      Thu 12-24, with content and code freeze on Wed 12-23 and no new scope."
>
> ...nine more flaws, each with a fix ready to paste into the plan.

The plain ask "Critique this plan before I accept it." on the same plan also caught both numbers and most of the same
risks, in 5 points. The command added a table that checks every number, three flaws the plain answer missed (a
character limit that does not say whether spaces or translations count, a sprint that starts tomorrow with no
backlog, both installers having to exist on launch day), and a fix ready to paste for each of its ten flaws. Both full
answers are in [examples/hostile-critique.md](examples/hostile-critique.md).

<details>
<summary><code>/boost:moonshot a CLI tool that renames photos by date</code> (unedited, shortened; <a href="examples/moonshot.md">full answer and the plain ask's</a>)</summary>

> **The moonshot: stop reading the date, start proving it**
>
> Every tool in this category does the same thing: read EXIF `DateTimeOriginal`, format it, rename. The accepted
> "that's just how it is" is that **the date is whatever the file says it is**. That is exactly where these tools
> fail: scans, WhatsApp-stripped images, cameras with the clock set to 2009, missing timezones, Takeout exports,
> edited copies.
>
> The moonshot is a tool that treats a photo's timestamp as an inference problem over the whole library, and outputs
> a date with a stated confidence and a traceable proof.
>
> - **Per-device clock models:** each camera gets an inferred offset and drift curve over time, found by matching the
>   same scene shot by a phone (network-synced clock) and a camera (not synced). One matched pair corrects thousands
>   of photos.
> - **Filenames that carry honest precision:** `2019-07-14T15.32.07+0200` for a GPS-verified shot, `2019-07-14~`
>   when only the day is certain, `1987-summer~` for a scan.
> - **How we would know it worked:** 90% confidence intervals contain the true time 90% of the time, because a
>   confidently wrong date is worse than no date.
>
> ...a twelve-month plan, where it could fail, and the first step: build the benchmark before the solver.

</details>

## Do they help? Measured against what you would type

Each command was compared with the plain sentence a user would type for the same job, on the same material, by blind
judges that read every pair twice with the sides swapped (Claude Opus 5.5 at high effort; W-L-T = pairs won, lost and
tied by the command, out of 6). The public run uses the shipped English texts on subjects written for it (wow-boost
in its 1.1 wording; the restored 1.2 text was measured separately, see BENCHMARKS.md). The results are committed and
the runner skips finished calls, so to repeat it, write to a new folder: `python bench/run.py run --out bench/rerun`.

| Command | Claude judges: value, depth | Gemini judge: value, depth | Checkable facts |
|---|---|---|---|
| hostile-critique | 5-0-1, 5-1-0 | 5-0-1, 5-1-0 | both arms found all 6 planted flaws |
| moonshot | 6-0-0, 6-0-0 | 3-1-2, 6-0-0 | |
| wow-boost | 4-0-2, 6-0-0 | 4-0-2, 6-0-0 | both arms found all 5 hidden facts |

An earlier round on the author's own projects (in Polish) measured all of them; its results are in the table under
[The commands](#the-commands) and in [BENCHMARKS.md](BENCHMARKS.md).

## Why they help

We also asked: is it the command's method, or just that it makes the model write more? The plain ask was given one
more sentence, "Be thorough and detailed: aim for about 1,500 words" (750 for wow-boost), and compared again with the
same command answers. Its answers came out 10-40% longer than the commands'.

| Command | Claude judges: value, depth | Gemini judge: value, depth |
|---|---|---|
| hostile-critique | 0-5-1, 0-6-0 | 0-5-1, 0-6-0 |
| moonshot | 1-4-1, **6-0-0** | 0-5-1, **6-0-0** |
| wow-boost | 1-4-1, 1-4-1 | 2-4-0, 0-5-1 |

So most of what the commands add is thoroughness: they make the model go deep without you having to ask for it in
words, and a plain ask that does ask for it gets as far or further on value. The exception is **moonshot's depth**: it
won every depth pair even against longer answers. What a "be thorough" sentence does not give you is the method
itself: hostile-critique's arithmetic table and paste-ready fixes, wow-boost's brief and measured facts, and `which`
picking the right mode for the moment. The judges also clearly favour longer answers in both directions, so treat
these numbers as a direction, not a law.

## The commands

| Command | Use it when | Measured against a plain ask |
|---|---|---|
| [`/boost:wow-boost`](plugins/boost/skills/wow-boost/SKILL.md) `<question>` | a deep, open-ended question asked in a few rough words: it rewrites your prompt as a full brief, measures facts from files first, then answers | **beats**; public run above |
| [`/boost:moonshot`](plugins/boost/skills/moonshot/SKILL.md) | you want the biggest possible idea: unlimited resources, twelve months | **beats**, and keeps its depth against a "be thorough" ask |
| [`/boost:hostile-critique`](plugins/boost/skills/hostile-critique/SKILL.md) | before committing to a plan, design or decision: every flaw with a ready fix, every number checked by arithmetic | **beats**; public run above |
| [`/boost:moonshot-grounded`](plugins/boost/skills/moonshot-grounded/SKILL.md) | the same ambition, inside the decisions your project has already made | **tie** (value 6-0-0, depth 6-0-0, one known item missed) |
| [`/boost:game-changer`](plugins/boost/skills/game-changer/SKILL.md) | after building something significant, or before ratifying a design: is there a 10x better alternative | **tie** (value 4-1-1, depth 5-0-1) |
| [`/boost:distill`](plugins/boost/skills/distill/SKILL.md) | a chosen plan about to be built: the leanest way to build each function, at most 3 cards to defer or cut | **tie** (value 5-1-0, depth 1-2-3) |
| [`/boost:unknown-unknowns`](plugins/boost/skills/unknown-unknowns/SKILL.md) `<agent or goal>` | whole classes of mechanism, approach or risk you are not asking about | **tie** (value 4-1-1, depth 0-3-3) |
| [`/boost:which`](plugins/boost/skills/which/SKILL.md) | you are not sure which command fits the moment | as good as asking plainly (24 of 24 right picks) |

The ties come from the earlier round on the author's private projects (6 pairs each, in Polish); they win more value
pairs than they lose but miss the rule. wow-boost ships its original September text again since 1.2.0: a later rewording lost to it 0-7-3 in a blind test
([BENCHMARKS.md](BENCHMARKS.md#wow-boost-the-original-text-restored-120)). A ninth command, gap-analysis, was removed in 1.1.0: its five-lens review lost
7 of 8 pairs to the plain sentence "What is this missing?", and a command that is a plain sentence adds nothing over
typing it. Just ask that. Two commands do more than answer: `wow-boost` shows you its brief, may hand
wide measuring to one subagent, and writes its full report to a file (for example `reports/<date>-<slug>.md`);
`unknown-unknowns` gives a ranked top 5, asks you 3-4 questions, and gives its 3 breakthroughs after you answer.

`moonshot` and `moonshot-grounded` are inspired by Kevin Bondzio's Moonshot prompt ("unlimited dev resources and 12
months").

## Limits

Small samples (6 pairs per command), judges that are language models and favour length, subjects too easy to show a
difference on checkable facts, and the ties measured only in the earlier private round. The method, the judge prompts,
the plain asks word for word, the cost and every limit are in [BENCHMARKS.md](BENCHMARKS.md).

## Support

claude-boost is free and open source. If one of its commands got you an answer you would not have asked for and you
want to say thanks, you can leave a tip on [Ko-fi](https://ko-fi.com/przemotar) (card, Apple Pay or Google Pay). A star
on GitHub or telling other Claude Code users about claude-boost helps just as much.

## Licence

Copyright 2026 Przemek Tarkowski. Licensed under Apache-2.0, see [LICENSE](LICENSE).
