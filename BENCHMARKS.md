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

**Ground truth** where a subject had known answers, graded per answer, blind, yes / partly / no:

- **hostile-critique:** one flaw per plan, two of them planted (a time total understated; a count read from a store the
  plan itself says does not exist).
- **distill:** a planted duplicate function in each plan must be cut or merged, and the core function kept.
- **gap-analysis:** gaps found by earlier reviews that did not use the command (11 items over 3 tools).
- **moonshot-grounded:** no proposal may break a settled decision without saying so.
- **which:** the right command for each of 12 situations.

## Decision rule (fixed in advance)

1. **Value met:** the command wins at least 4 of the 6 value pairs, loses at most 1, and loses no subject outright.
2. **Depth against:** more depth pairs lost than won. This blocks a win.
3. **Ground truth no worse:** items where the command scored worse are no more than items where it scored better.
4. **Beats plain** when value is met, depth is not against and ground truth is no worse; or when ground truth is
   clearly better (improved minus worsened at least 2) with value and depth not against. Anything else is a tie or a
   loss.
5. `which` is graded on its picks only: it beats plain if it gets at least 3 more situations right.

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

Three commands were rewritten or re-measured after this round, on 4 new subjects × 2 answers (8 pairs):

| Command | What happened | Shipped text |
|---|---|---|
| hostile-critique | the first text lost (value 2-3-1, depth 2-4-0). A rewrite that asks for a ready fix per flaw and checks every number by arithmetic then **beat** the plain ask: value 7-1-0 (p 0.07), depth 5-3-0, ground truth 31 vs 28 of 32 points (2 known flaws per subject, graded yes 2 / partly 1 / no 0 for each of 8 answers: 1 item better, 1 worse, 6 the same) | the rewrite |
| gap-analysis | a five-lens procedure tied (value 1-1-4) and then lost to the plain sentence on new subjects: value 0-7-1 (p 0.016), depth 0-8-0 (p 0.008); ground truth 37 vs 40 of 40 points against it | the plain sentence itself |
| unknown-unknowns | a shorter rewrite capped at 900 words lost to the plain ask: value 0-8-0, depth 0-6-2 | the original, longer text |

**Why the ties ship.** They are close calls on a strict rule, not losses: each wins more value pairs than it loses.
The table says which ones are clear and which are not, so you can pick.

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
  may be length. game-changer won with answers the same length as plain; for unknown-unknowns the depth judge preferred
  the shorter answer.
- **Small n.** 6 pairs per command (8 in the re-measure rounds). 6-0 gives p = 0.03; 4-1 or 5-1 could be chance.
- **One model family.** Claude judged Claude. The judges were not calibrated against human readers.
- **Easy truths.** Several planted flaws were found by both arms, so those truths could show a loss but hardly a gain.
- **Text, not the installed plugin.** The arms were the prompt texts in a fresh session; real use runs in a session
  with your files and history.
- **Language and wording.** The plain asks and several command texts were measured in Polish; this repository ships
  English translations, and both moonshot commands ship in a light rewording. Those exact texts are not separately
  measured.
- **Private subjects.** The subjects are one person's real projects, so the raw answers are not published.

Total spend for the main round: about 61 USD at API list price (run on a subscription), 144 answers, no retries.
