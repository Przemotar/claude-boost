# hostile-critique vs a plain ask

Full, unedited answers from Claude Opus 5.5 (default settings, a fresh `claude -p` session with no project files), run on 2026-11-22. One answer per arm: an illustration, not the benchmark.

## Input

> Plan: ship the v2 landing page in 3 sprints of 2 weeks starting Monday 2026-11-23, launch on 2026-12-28; the hero text must stay under 120 characters: 'Rename thousands of photos by their real capture date in one click, on Windows and macOS, with an undo that always works.'

## `/boost:hostile-critique` + the input

### Hostile critique: v2 landing page plan

The plan fails its own numbers twice: the hero text is over its limit, and the launch date falls a week before the third sprint ends.

#### Arithmetic checks

| Item | Plan says | What came out | Verdict |
|---|---|---|---|
| Start date | Monday 2026-11-23 | 2026-11-23 is a Monday (tomorrow) | OK |
| Duration | 3 sprints × 2 weeks | 6 weeks = 42 days, ending Sunday 2027-01-03 | — |
| Launch date | 2026-12-28 | Monday, exactly 35 days (5 weeks) after the start, which is day 1 of sprint 3's second week | **Fails** |
| Hero length | under 120 characters (max 119) | 100 letters and punctuation + 21 spaces = **121** | **Fails by 2** |

Sprint calendar:
- **Sprint 1:** Mon 11-23 to Sun 12-06.
- **Sprint 2:** Mon 12-07 to Sun 12-20.
- **Sprint 3:** Mon 12-21 to Sun 2027-01-03.

#### Flaws and fixes

1. **Launch comes before the work ends.** Three full sprints allow a launch no earlier than Monday 2027-01-04.
   - **Fix if 12-28 is fixed:** "Sprints 1 and 2 as planned; sprint 3 is a 4-day hardening sprint, Mon 12-21 to Thu 12-24, with content and code freeze on Wed 12-23 and no new scope."
   - **Fix if scope is fixed:** "Launch Tuesday 2027-01-05."

2. **Capacity is overstated even for five weeks.** Before 12-28 there are 25 weekdays, not the 30 that three sprints imply. Fri 12-25 is a holiday, which leaves 24, or fewer if the team observes Thu 11-26 (US Thanksgiving) or 12-24. Full sprint 3 also loses Fri 2027-01-01.
   - **Fix:** "Plan capacity is 24 working days minus booked leave; collect leave dates by Tue 11-24 and size scope to that."

3. **The launch day is the worst of the year.** Monday 12-28 sits between Christmas and New Year, when traffic is low and people are away. The final checks would also land on 12-24.
   - **Fix:** "Named on-call owner for 12-28 to 12-30, and a rollback to the v1 page tested by 12-23." Otherwise take the 01-05 launch from flaw 1.

4. **Hero text is 121 characters against a limit of 119.**
   - **Minimal fix (118):** "Rename thousands of photos by their real capture date in one click, on Windows and macOS, with undo that always works."
   - **Recommended fix (105):** "Rename thousands of photos by their real capture date in one click, on Windows and macOS, with full undo."

5. **"An undo that always works" is an absolute promise.** One failed undo (files moved, a drive unplugged, a sync conflict) turns the headline into a credibility or legal problem.
   - **Fix:** Use the 105-character version, or add "The undo claim is backed by a documented test matrix signed off before the freeze."

6. **"Real capture date" and "one click" are unqualified.** Photos without EXIF data (screenshots, messaging-app exports, scans) have no capture date.
   - **Fix:** "Sub-headline or FAQ states the fallback for files without capture metadata; 'one click' is verified against the actual v2 flow on both operating systems."

7. **The limit itself is underspecified.** "Under 120" does not say whether spaces count or whether it applies to translations, which often run 20–30% longer.
   - **Fix:** "Hero is at most 119 characters including spaces and punctuation, per language, checked automatically in the build."

8. **The plan has dates but no content.** There is no scope per sprint, owner, definition of done or success metric.
   - **Fix:** "Sprint 1: copy and design signed off. Sprint 2: build, analytics, both download links live. Sprint 3: QA, performance, freeze. Owner: [name]. Success: [conversion target] measured 14 days after launch."

9. **It starts tomorrow.** Today is Sunday 11-22, so sprint 1 needs a ready backlog now.
   - **Fix:** "Mon 11-23 is planning day; sprint 1 has 9 working days."

10. **There is an unstated dependency on the product.** The headline promises Windows and macOS, so both v2 builds must be downloadable on launch day.
    - **Fix:** "Go/no-go on Wed 12-23: both installers are public, or the hero names only the shipped platform."

## Plain ask: "Critique this plan before I accept it." + the input

Don't accept it as written: the timeline contradicts itself and the hero text breaks its own limit.

1. **The dates don't add up.** Three 2-week sprints starting Monday 2026-11-23 run through Sunday 2027-01-03 (last working day Friday 2027-01-01). A 2026-12-28 launch falls at the start of the final week of sprint 3, so the plan really has 5 weeks of work, not 6. Either cut the scope to 5 weeks or move the launch to 2027-01-04 or later.

2. **The hero text is 121 characters, not under 120.** You need to cut at least 2 characters. Two options that keep every claim:
   - "Rename thousands of photos by real capture date in one click, on Windows and macOS, with an undo that always works." (115)
   - "Rename thousands of photos by their real capture date in one click on Windows and macOS, with undo that always works." (117)

3. **The launch date is poorly placed.** December 28 sits between Christmas and New Year, when traffic and press attention are low and your own team is likely on leave if something breaks. Sprint 3 (Dec 21 – Jan 1) also contains both holidays, so its real capacity is closer to 6–7 working days than 10. A launch in the week of January 4 or 11 fixes both this and the arithmetic in point 1.

4. **"An undo that always works" is an absolute promise.** It can fail if files are moved, edited or deleted after the rename, or sit on a disconnected drive. If the product can't guarantee it in those cases, soften it (for example "with full undo"), which also helps the character count.

5. **The plan has no content beyond dates and one sentence.** It doesn't say what each sprint delivers, who owns it, or what "shipped" means. I'd add a per-sprint goal before accepting, with the final days reserved for QA and a launch checklist.

A smaller copy point: "real capture date" assumes readers know that file dates often differ from when the photo was taken. "The date they were taken" may land better with a non-technical audience, if you can make it fit.
