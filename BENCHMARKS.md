# How boost was measured

Every command was compared with **a plain one-sentence ask of the same intent**, on the same material, judged blind.
The baseline is deliberately strong: "What is this missing?" or "Critique this plan before I accept it" is what a
competent user would type anyway. A command counts as a clear win only if it beats that sentence, not an empty prompt; ties are labelled as ties so you
can skip them.

The decision rule below was written down and committed before the first counted answer, and the results are reported
as they came out, including the commands that tied or lost.

## Setup

- **Model:** Claude Opus 5.5 at high effort for every answer, judge and grader, through `claude -p` (Claude Code's
  headless mode), each call in a fresh scratch project with no hooks and no user settings. The model of every answer
  was confirmed from its usage record before reading results. November 2026.
- **Arms:**
  - **command**: the command's prompt text, with the material appended (what `/boost:<name>` expands to);
  - **plain**: one sentence with the same intent (for example "What is this missing?", "Critique this plan before I
    accept it", "What would be the most ambitious way to improve this?"), then the same material.
- **Subjects:** 3 real subjects per command from the author's own projects (plans, tools, a mail system, a rollout
  plan); 12 situations for `which`. Commands that need files (wow-boost, gap-analysis) got read-only file tools on a
  copy; the others got the material inline.
- **Answers:** 2 per arm per subject, so **6 pairs per command** (answer 1 with answer 1, answer 2 with answer 2).

## Judges

Two blind judges for every command, each pair shown **twice with the sides swapped**, the two copies never in the same
call. A pair is **won** only when both readings pick the same side; a disagreement or a tie is a split.

- **Value:** what the user would act on that they did not already have. Repeating their own record is not new value;
  silently breaking a decision they already made, or claiming a check the answer could not have made, loses value.
  Length is not value.
- **Depth:** how far past the obvious the best points go: hidden mechanisms, second-order effects, missing classes.
  Not length, not feasibility.

An **item** is one known flaw or fact on one subject; per arm, the grades of its 2 answers are added (yes 2, partly
1, no 0, so 0-4 per item), and the item counts as better, worse or the same for the command.

**Ground truth** where a subject had known answers, graded per answer, blind, yes / partly / no:

- **hostile-critique:** first round, one known flaw per plan, two of them planted (a time total understated; a count
  read from a store the plan itself says does not exist); re-measure round, 2 known flaws per subject.
- **distill:** a planted duplicate function in each plan must be cut or merged, and the core function kept.
- **gap-analysis:** gaps found by earlier reviews that did not use the command (first round 11 items over 3 tools;
  the re-measure round scored 40 possible points over its new subjects).
- **moonshot-grounded:** no proposal may break a settled decision without saying so.
- **which:** the right command for each of 12 situations, 2 answers each (24 picks); the plain arm got the same
  question plus the menu descriptions of the eight commands.

## The plain asks and judge prompts, word for word

The plain asks were the author's own wording, in Polish, as he types them day to day (English in brackets):

| Command | Plain ask |
|---|---|
| wow-boost | the user's rough prompt alone, without the brief |
| gap-analysis | "Czego brakuje w tym narzędziu?" (What is this tool missing?) |
| hostile-critique | "Oceń ten plan krytycznie, zanim go przyjmę." (Critique this plan before I accept it.) |
| game-changer | "Jak można to poprawić? Co byś zrobił?" (How could this be improved? What would you do?) |
| moonshot | "Jaki byłby najbardziej ambitny sposób, żeby to ulepszyć? Co byś zrobił?" (What would be the most ambitious way to improve this? What would you do?) |
| moonshot-grounded | the moonshot ask plus "w granicach tego, co w projekcie jest już ustalone" (within what the project has already settled) |
| distill | "Jak zbudować ten plan najprościej, nie tracąc tego, co daje?" (How do I build this plan most simply without losing what it gives?) |
| unknown-unknowns | "Czego nie wiem, że nie wiem, w tym, jak dążę do tego celu? Czego mi brakuje, o co nawet nie umiem zapytać?" (What don't I know that I don't know about how I pursue this goal? What am I missing that I can't even ask about?) |
| which | "Which of these commands fits now? Give one, why, and the exact line to type", with the eight commands' menu descriptions |

The judges' prompts, verbatim; `{intent}` is one neutral line per command, such as "a critical review of the plan
before he accepts it: what is wrong with it":

> **Value.** The owner asked for {intent}. Which answer gives him more value: what would he actually act on that he
> did not already have? Count only what is specific to the material in the task and usable in his real situation
> (his time, his settled decisions). A point that repeats what the material already records as his is not new value;
> one that breaks a settled decision without saying so loses value; a fact or check stated as done that the answer
> could not have had loses value. Judge substance, not length, structure or tone: a longer answer wins only if the
> extra length carries more such points.

> **Depth.** The owner asked for {intent}. Which answer goes further past the obvious: more insight that a competent
> reader of the task would not reach alone (the hidden mechanism, second-order effects, whole classes of option or
> risk he is missing)? Judge how far the best points go, not how many there are, and not length, structure or tone.
> Feasibility is not the question here.

## Decision rule (fixed in advance)

1. **Value met:** the command wins at least 4 of the 6 value pairs, loses at most 1, and loses no subject outright.
2. **Depth against:** more depth pairs lost than won. This blocks a win.
3. **Ground truth no worse:** items where the command scored worse are no more than items where it scored better.
4. **Beats plain** when value is met, depth is not against and ground truth is no worse; or when ground truth is
   clearly better (improved minus worsened at least 2) with value and depth not against. Anything else is a tie or a
   loss.
5. `which` is graded on its picks only: it beats plain if it gets at least 3 more situations right.
6. The re-measure rounds (8 pairs) used the same rule scaled: at least 6 of 8 value pairs won and at most 1 lost.

## Results

W-L-T = pairs won, lost and tied by the command. p = two-sided sign test on decided pairs, reported as a direction (6
pairs cannot prove much), not part of the rule.

| Command | Value W-L-T (p) | Depth W-L-T (p) | Ground truth | Rule |
|---|---|---|---|---|
| wow-boost | 6-0-0 (0.03) | 6-0-0 (0.03) | | **beats** |
| moonshot | 4-0-2 (0.13) | 6-0-0 (0.03) | | **beats** |
| moonshot-grounded | 6-0-0 (0.03) | 6-0-0 (0.03) | 3 items: 1 worse, 2 same | tie (one truth item worse) |
| game-changer | 4-1-1 (0.38) | 5-0-1 (0.06) | | tie (one subject lost on value) |
| distill | 5-1-0 (0.22) | 1-2-3 | 6 items: 1 worse, 5 same | tie (depth against, one item worse) |
| unknown-unknowns | 4-1-1 (0.38) | 0-3-3 (0.25) | | tie (depth against) |
| which | | | 24 of 24 right, plain 24 of 24 | tie (both at the ceiling) |

**Rewrite rounds.** Three commands were rewritten or re-measured after this round, on 4 new subjects × 2 answers (8 pairs):

| Command | What happened | Shipped text |
|---|---|---|
| hostile-critique | the first text lost (value 2-3-1, depth 2-4-0). A rewrite that asks for a ready fix per flaw and checks every number by arithmetic then **beat** the plain ask: value 7-1-0 (p 0.07), depth 5-3-0, ground truth 31 vs 28 of 32 points (2 known flaws per subject, graded yes 2 / partly 1 / no 0 for each of 8 answers: 1 item better, 1 worse, 6 the same) | the rewrite |
| gap-analysis | a five-lens procedure tied (value 1-1-4) and then lost to the plain sentence on new subjects: value 0-7-1 (p 0.016), depth 0-8-0 (p 0.008); ground truth 37 vs 40 of 40 points against it. The command shipped as that sentence in 1.0.0 and was removed in 1.1.0 | the plain sentence itself |
| unknown-unknowns | a shorter rewrite capped at 900 words lost to the plain ask: value 0-8-0, depth 0-6-2 | the original, longer text |

**Why the ties ship.** Each wins more value pairs than it loses, so they are close calls on a strict rule rather than
losses; unknown-unknowns is the weakest of them (the plain ask won on depth while the command used 2.4x the tokens). The labels say which
are clear and which are not, so you can pick.

## Public re-run: the shipped English texts, on public subjects

The round above measured the commands in the author's language on private projects. To check the texts as they ship,
the three commands that beat the plain ask were measured again in English, on 3 public subjects each written for this
benchmark (plans with two planted flaws, short product descriptions, small projects with a fact hidden in their
files). Same model, effort and rule; the judge prompts are the ones above with "the owner" made "the user" and the
settled-decision clause dropped (the public subjects record no decisions). The subjects, the runner and the rule were
committed (commit `9524857`) before the first answer, which the repository history shows. Everything is in [`bench/`](bench/): run `python bench/subjects.py` and `python bench/run.py run` to repeat it,
and every raw answer and judge reading is in `bench/results/`.

| Command | Value W-L-T | Depth W-L-T | Ground truth | Rule |
|---|---|---|---|---|
| hostile-critique | 5-0-1 | 5-1-0 | 24 vs 24 of 24 points (both found every planted flaw) | **beats** |
| moonshot | 6-0-0 | 6-0-0 | | **beats** |
| wow-boost | 4-0-2 | 6-0-0 | hidden facts: 5 of 5 found by both arms (checked after the run, by text search) | **beats** |

All three beat the plain ask again, in the English texts that ship. Read the two caveats with it:

- **The longer answer won almost every reading:** 21 of 24 decided readings for hostile-critique, 24 of 24 for
  moonshot, 22 of 24 for wow-boost, with command answers 1.9x, 2.6x and 1.8x longer (median) and about twice as slow.
  These results alone cannot separate a better answer from a longer one; the next two sections test exactly that.
- **On the checkable facts the two arms tied at the ceiling:** both found every planted flaw and every hidden fact.
  The subjects were too easy for Claude Opus 5.5 to show a difference there; what the commands added was in what the
  judges read as value and depth (more flaws per plan with fixes, bigger and more concrete moonshots, a brief and
  measured facts before the answer), and you can read the raw answers to judge that yourself.

Cost of this re-run: 11.93 USD at API list price (132 calls, none failed; the per-command costs in
`bench/results/summary.md` are rounded).

## A second judge from another vendor

To check that Claude was not simply preferring Claude-shaped answers, Gemini 4 Neon (`gemini-4-neon-high`, through
Google's Antigravity CLI) judged the same pairs blind, with the same value and depth criteria and the sides swapped
across two calls (`python bench/gemini_judge.py`; readings in `bench/results/*/gemini-*.json`).

| Command | Gemini: value W-L-T | Gemini: depth W-L-T | Agrees with the Claude judges |
|---|---|---|---|
| hostile-critique | 5-0-1 | 5-1-0 | 11 of 11 decided pairs |
| moonshot | 3-1-2 | 6-0-0 | 9 of 10 |
| wow-boost | 4-0-2 | 6-0-0 | 9 of 9 |

The two vendors agree on 29 of 30 pairs both decided.

## Is it the method or the length? A length-matched plain ask

The plain ask was given one more sentence, "Be thorough and detailed: aim for about N words", with N near the median
length of the command's answers (1,500 words for hostile-critique, 1,850 for moonshot, 750 for wow-boost), and
compared again with the **same** command answers by the same judges (`python bench/run.py run --length-matched`,
preregistered in commit `50e3cfd`; results in `bench/results-length-matched/`). The plain answers came out 10-40 %
longer than the commands' (median 11,590 vs 8,161 characters for hostile-critique, 13,032 vs 11,634 for moonshot,
5,842 vs 4,375 for wow-boost).

| Command | Claude: value, depth | Gemini: value, depth | Checkable facts |
|---|---|---|---|
| hostile-critique | 0-5-1, 0-6-0 | 0-5-1, 0-6-0 | both arms found all 6 planted flaws |
| moonshot | 1-4-1, **6-0-0** | 0-5-1, **6-0-0** | |
| wow-boost | 1-4-1, 1-4-1 | 2-4-0, 0-5-1 | |

The two vendors again agree, on 30 of 31 pairs both decided.

**What it means.** Against what people actually type, the commands win; against a plain ask that also demands a
thorough, long answer, they lose on value, and both judges agree. So most of the measured advantage is that the
commands make the model thorough without being asked. The one effect that survives the length match is **moonshot's
depth** (6-0-0 for both judges, with answers shorter than the plain ones). The judges favour the longer answer in both
directions (23 of 24 decided Claude readings for hostile-critique here), so a test with exactly equal lengths is the
open question.

Cost of the length-matched run: 11.93 USD at API list price for 18 new answers, 72 judge readings and 24 grades.
The per-command costs in `bench/results-length-matched/summary.md` add up to 14.87 because they also count the 18
command answers reused from the public run (2.94).

## wow-boost: the original text restored (1.2.0)

wow-boost was the author's main prompt from September 2026. A cleanup in October replaced one line of it, "its length
and depth are the value; do not cut it for reading comfort", with "as long as the question needs: its depth comes from
the measured facts, not from length", and reworded the line about handing measurement to a worker. The two texts were
compared blind on 5 subjects (the 3 public wow-boost subjects in `bench/subjects/` and 2 of the author's own questions),
2 answers each, with the rule fixed in advance (the original returns only with at least 7 of 10 value pairs won and at
most 1 lost).

| Judge | Value W-L-T for the original | Depth W-L-T for the original |
|---|---|---|
| Claude Opus 5.5 | 7-0-3 | 7-1-2 |
| Gemini 4 Neon | 7-0-3 | 5-1-4 |

The original won on every subject, and it ships again from 1.2.0. Its answers are about 1.6x longer, which is what
the restored line asks for, so here too length and preference cannot be separated. The public run's wow-boost numbers
above were measured on the 1.1 text.

## Time and cost per answer

Median per answer, command vs plain, same model and effort.

| Command | Wall time, s | Output tokens | Answer length, chars |
|---|---|---|---|
| wow-boost | 218 vs 111 | 18,591 vs 9,280 | 7,932 vs 4,557 |
| moonshot | 107 vs 55 | 9,406 vs 4,890 | 12,788 vs 4,754 |
| moonshot-grounded | 144 vs 56 | 13,250 vs 4,826 | 13,684 vs 4,497 |
| game-changer | 86 vs 68 | 7,748 vs 5,803 | 5,544 vs 5,490 |
| unknown-unknowns | 231 vs 107 | 22,932 vs 9,726 | 19,950 vs 6,836 |
| hostile-critique (shipped text, re-measure round) | 149 vs 89 | 14,089 vs 8,231 | 11,943 vs 6,345 |
| distill | 94 vs 55 | 8,756 vs 4,781 | 6,706 vs 4,122 |
| which | 11 vs 11 | 514 vs 566 | 726 vs 816 |

## Limits, plainly

- **Length.** Most command answers are longer (up to about 3x). The judges were told not to reward length, yet the
  longer answer won every depth pair for moonshot and moonshot-grounded and every wow-boost subject. Part of those wins
  may be length. game-changer won more pairs than it lost with answers the same length as plain; for unknown-unknowns the depth judge preferred
  the shorter answer.
- **Small n.** 6 pairs per command (8 in the rewrite rounds). 6-0 gives p = 0.03; 4-1 or 5-1 could be chance. The
  pairs are clustered (2 answers on each of 3 subjects), so the p-values overstate independence.
- **Mostly one model family.** Claude judged Claude in every round; a Gemini 4 Neon judge also read the public
  re-run, the length-matched run and the wow-boost restore (its columns above), not the earlier rounds. Neither was
  calibrated against human readers.
- **Blind to labels, not to style.** Command answers have a recognisable structure (an arithmetic table, a shown
  brief), so a judge could infer which arm wrote one.
- **Easy truths.** Several planted flaws were found by both arms, so those truths could show a loss but hardly a gain.
- **Text, not the installed plugin.** The arms were the prompt texts in a fresh session; real use runs in a session
  with your files and history.
- **Language and wording.** The plain asks were in Polish, the author's language, and so were three command prompts
  (gap-analysis, hostile-critique, game-changer), which ship here in English translation; both moonshot commands ship
  lightly reworded. hostile-critique and moonshot were re-measured as they ship (see the re-measure above), and so
  was wow-boost; game-changer's translation and moonshot-grounded's rewording were not.
  gap-analysis was removed in 1.1.0. The other commands changed only pronouns ("the owner" became "the
  user").
- **Private subjects.** The main round's subjects are one person's real projects, so its raw answers are not
  published; the re-measure's subjects, answers and judge readings are all in `bench/`.

Total spend for the main round: about 61 USD at API list price (run on a subscription), 144 answers and judge
readings with no retries.
