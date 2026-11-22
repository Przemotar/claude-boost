# claude-boost

**Nine slash commands for [Claude Code](https://claude.com/claude-code), each benchmarked blind against the plain
one-sentence prompt you would have typed anyway.**

Most prompt collections are judged by how they sound. These were judged by whether they beat a competent plain ask
on real work, in blind pairwise comparisons with the sides swapped and the decision rule fixed in advance. Three win
clearly, four lean ahead, and the ones that lost were rewritten or replaced. All of it is in
[BENCHMARKS.md](BENCHMARKS.md).

```
/boost:hostile-critique   /boost:moonshot   /boost:wow-boost   /boost:game-changer   /boost:distill
/boost:gap-analysis       /boost:moonshot-grounded             /boost:unknown-unknowns   /boost:which
```

## What it looks like

A three-line launch plan, then `/boost:hostile-critique`:

> Plan: ship the v2 landing page in 3 sprints of 2 weeks starting Monday 2026-11-23, launch on 2026-12-28; the hero
> text must stay under 120 characters: "Rename thousands of photos by their real capture date in one click, on Windows
> and macOS, with an undo that always works."

The answer (excerpt, unedited):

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
>    - **Fix if scope is fixed:** "Launch Tuesday 2027-01-05."
>
> ...eight more flaws, each with a fix ready to paste into the plan.

<details>
<summary><code>/boost:moonshot a CLI tool that renames photos by date</code> (excerpt)</summary>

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

## Install

In Claude Code:

```
/plugin marketplace add Przemotar/claude-boost
/plugin install boost@claude-boost
```

Then start a prompt with a command's full name:

```
/boost:wow-boost how should we structure the test suite for this repo?
```

Plugin commands are namespaced, so type `/boost:wow-boost`, not `/wow-boost`. Every command takes an optional
argument; without one it works on what is already in the conversation. Only `which` is visible to the model, so you
can ask "which boost fits now?" and Claude will recommend one; the others run only when you type them.

## The commands

| Command | Use it when | Measured against a plain ask |
|---|---|---|
| `/boost:wow-boost <question>` | a deep, open-ended question asked in a few rough words: it rewrites your prompt as a full brief, measures facts from files first, then answers | **wins**: value 6-0, depth 6-0 |
| `/boost:moonshot` | you want the biggest possible idea: unlimited resources, twelve months | **wins**: value 4-0-2, depth 6-0 |
| `/boost:hostile-critique` | before committing to a plan, design or decision: every flaw with a ready fix, every number checked by arithmetic | **wins**: value 7-1, depth 5-3, known flaws 31 vs 28 of 32 points |
| `/boost:moonshot-grounded` | the same ambition, inside the decisions your project has already made | **ahead**: value 6-0, depth 6-0; missed one known item |
| `/boost:game-changer` | after building something significant, or before ratifying a design: is there a 10x better alternative | **ahead**: value 4-1-1, depth 5-0-1 |
| `/boost:distill` | a chosen plan about to be built: the leanest way to build each function, at most 3 cards to defer or cut | **ahead on value** 5-1, not deeper |
| `/boost:unknown-unknowns <agent or goal>` | whole classes of mechanism, approach or risk you are not asking about | **ahead on value** 4-1-1; the plain ask went deeper |
| `/boost:gap-analysis <target>` | something already built: what does it fundamentally miss | **is** the plain sentence: a 5-step procedure lost to it 0-7-1 |
| `/boost:which` | you are not sure which command fits the moment | as good as asking plainly; lists the commands for the model |

Pairs won-lost-tied out of 6 (8 for hostile-critique), Claude Opus 5.5, November 2026. Most commands give longer
answers and take 1.3-2.6x the time of a plain ask, and part of the moonshot and wow-boost wins may be length: see
[BENCHMARKS.md](BENCHMARKS.md) for the method, the rule, the cost and the limits.

Two commands do more than answer: `wow-boost` shows you the brief it wrote, may hand wide measuring to one subagent,
and writes its full report to a file (for example `reports/<date>-<slug>.md`); `unknown-unknowns` ends with 3-4
questions for you and gives its final picks after you answer.

`moonshot` and `moonshot-grounded` are inspired by Kevin Bondzio's Moonshot prompt ("unlimited dev resources and 12
months").

## Licence

Copyright 2026 Przemysław Tarkowski. Licensed under Apache-2.0, see [LICENSE](LICENSE).
