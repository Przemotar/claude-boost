# claude-boost

**Nine slash commands for [Claude Code](https://claude.com/claude-code), benchmarked blind against the plain
one-sentence prompt you would have typed anyway.**

They critique a plan with every number checked, turn a rough question into a measured brief, push a design to its
moonshot or cut it to a lean first version. Only `which` is loaded into the model's context; the other eight cost
nothing until you type them.

Most prompt collections are judged by how they sound. These were tested blind against a plain one-sentence ask on real
work, with the sides swapped and the decision rule fixed in advance. **Three beat it** (won at least 4 of 6 blind pairs on value and
lost at most one), **four tie it**, `which` ties at the ceiling (24 of 24 right picks), and **one elaborate five-lens
review lost 7 of 8 pairs to the sentence "What is this missing?", so that sentence is what ships.** The three winners were then measured again as they ship, in English on public subjects, and
beat the plain ask again; that run is in [`bench/`](bench/) with every raw answer, so you can repeat it. Everything is
in [BENCHMARKS.md](BENCHMARKS.md), including the judge prompts and the plain asks, word for word.

Caveats up front: 6 pairs per command, Claude judged Claude, the longer answer won almost every reading (command
answers run about 2x longer, and `moonshot` asks for length outright), on checkable facts the commands and the plain
ask tied at the ceiling, and the four ties were measured only on the author's private projects.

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

Remove it from a terminal with `claude plugin uninstall boost@claude-boost`.

Plugin commands are namespaced, so type `/boost:wow-boost`, not `/wow-boost`. Every command takes an optional
argument; without one it works on what is already in the conversation. Only `which` is visible to the model, so you
can ask "which boost fits now?" and Claude will recommend one; the others run only when you type them.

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

For comparison, the plain ask "Critique this plan before I accept it." on the same input also caught both numbers
and most of the same risks (holidays, the absolute undo promise, sprints with no content), in 5 points and about
2,000 characters. The command added a table that checks every number, three flaws the plain answer missed (a
character limit that does not say whether spaces or translations count, a sprint that starts tomorrow with no
backlog, both installers having to exist on launch day), and a fix ready to paste for each of its ten flaws, in about
4,000 characters. Whether that is worth more is what the benchmark measured: on three other public plans the command won value 5-0-1
and depth 5-1-0, and both arms found every planted flaw ([public re-run](BENCHMARKS.md#public-re-run-the-shipped-english-texts-on-public-subjects)). Both full answers are in
[examples/hostile-critique.md](examples/hostile-critique.md).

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

## The commands

| Command | Use it when | Measured against a plain ask |
|---|---|---|
| [`/boost:wow-boost`](plugins/boost/skills/wow-boost/SKILL.md) `<question>` | a deep, open-ended question asked in a few rough words: it rewrites your prompt as a full brief, measures facts from files first, then answers | **beats**: value 6-0-0, depth 6-0-0; public re-run 4-0-2, 6-0-0 |
| [`/boost:moonshot`](plugins/boost/skills/moonshot/SKILL.md) | you want the biggest possible idea: unlimited resources, twelve months | **beats**: value 4-0-2, depth 6-0-0; public re-run 6-0-0, 6-0-0 |
| [`/boost:hostile-critique`](plugins/boost/skills/hostile-critique/SKILL.md) | before committing to a plan, design or decision: every flaw with a ready fix, every number checked by arithmetic | **beats**: value 7-1-0, depth 5-3-0 (rewrite round, of 8); public re-run 5-0-1, 5-1-0; known flaws 31 vs 28 of 32, then 24 vs 24 |
| [`/boost:moonshot-grounded`](plugins/boost/skills/moonshot-grounded/SKILL.md) | the same ambition, inside the decisions your project has already made | **tie** (value +): value 6-0-0, depth 6-0-0, but 1 of 3 truth items worse |
| [`/boost:game-changer`](plugins/boost/skills/game-changer/SKILL.md) | after building something significant, or before ratifying a design: is there a 10x better alternative | **tie** (value +): value 4-1-1, depth 5-0-1; lost one subject |
| [`/boost:distill`](plugins/boost/skills/distill/SKILL.md) | a chosen plan about to be built: the leanest way to build each function, at most 3 cards to defer or cut | **tie** (value +): value 5-1-0, depth 1-2-3, 1 of 6 truth items worse |
| [`/boost:unknown-unknowns`](plugins/boost/skills/unknown-unknowns/SKILL.md) `<agent or goal>` | whole classes of mechanism, approach or risk you are not asking about | **tie** (value +): value 4-1-1, depth 0-3-3; the plain ask went deeper |
| [`/boost:gap-analysis`](plugins/boost/skills/gap-analysis/SKILL.md) `<target>` | something already built: what does it fundamentally miss | **is** the plain sentence: a five-lens procedure tied it (1-1-4), then lost to it 0-7-1 |
| [`/boost:which`](plugins/boost/skills/which/SKILL.md) | you are not sure which command fits the moment | as good as asking plainly; lists the commands for the model |

Pairs won-lost-tied out of 6; 8 in the rewrite rounds (hostile-critique, gap-analysis, unknown-unknowns). The
public re-run uses 6 pairs on public subjects and can be repeated from `bench/`. Claude Opus 5.5, November 2026. Most commands give longer
answers and take 1.3-2.6x the time of a plain ask, and part of the moonshot and wow-boost wins may be length: see
[BENCHMARKS.md](BENCHMARKS.md) for the method, the rule, the cost and the limits.

Two commands do more than answer: `wow-boost` shows you the brief it wrote, may hand wide measuring to one subagent,
and writes its full report to a file (for example `reports/<date>-<slug>.md`); `unknown-unknowns` gives a ranked top 5,
asks you 3-4 questions, and after you answer gives its 3 breakthroughs.

`moonshot` and `moonshot-grounded` are inspired by Kevin Bondzio's Moonshot prompt ("unlimited dev resources and 12
months").

## Licence

Copyright 2026 Przemysław Tarkowski. Licensed under Apache-2.0, see [LICENSE](LICENSE).
