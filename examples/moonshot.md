# moonshot vs a plain ask

Full, unedited answers from Claude Opus 5.5 (default settings, a fresh `claude -p` session with no project files), run on 2026-11-22. One answer per arm: an illustration, not the benchmark.

## Input

> a CLI tool that renames photos by date

## `/boost:moonshot a CLI tool that renames photos by date`

### The moonshot: stop reading the date, start proving it

Every tool in this category does the same thing: read EXIF `DateTimeOriginal`, format it, rename. The accepted "that's just how it is" is that **the date is whatever the file says it is**. That is exactly where these tools fail: scans, WhatsApp-stripped images, cameras with the clock set to 2009, missing timezones, Takeout exports, edited copies.

The moonshot is a tool that treats a photo's timestamp as an inference problem over the whole library, and outputs a date with a stated confidence and a traceable proof.

#### 1. A library-wide temporal solver
The solver never dates a file in isolation. Every photo contributes evidence to one global constraint model:

- **Hard clocks:** GPS time (true UTC), sub-second fields, and shutter counters in maker notes, which give a strictly monotone ordering per camera body even when the clock is wrong.
- **Per-device clock models:** each camera gets an inferred offset and drift curve over time, found by matching the same scene shot by a phone (network-synced clock) and a camera (not synced). One matched pair corrects thousands of photos.
- **Physics:** with a known location, sun elevation and shadow direction constrain time of day and season; with a known time, they constrain location.
- **Content:** visible clocks, calendars, receipts, screens and newspapers; phone and car models as "not before" bounds; vegetation and snow; children's apparent age against the rest of the library.
- **Physical-print forensics for scans:** paper border styles, lab date stamps on the back, film stock, and frame numbers on the negative strip.
- **Weak evidence:** filesystem times, original filename patterns, sidecars, album membership, and position in a burst.

The output is a posterior per photo, not a string.

#### 2. Filenames that carry honest precision
The name encodes what is actually known:

- `2019-07-14T15.32.07+0200` for a GPS-verified shot.
- `2019-07-14~` when only the day is certain.
- `1987-summer~` for a scan.

The precision degrades lexically, so sorting still works. `explain <file>` prints the chain of evidence behind the date, and every claim is contestable. Correct one photo ("this was Anna's 5th birthday") and the correction propagates through the constraint graph to re-date hundreds of neighbours.

#### 3. Renaming that cannot lose anything
- **Content-addressed identity:** a file is its pixels, not its path, so the tool recognises a photo after re-encoding, cropping or metadata stripping, and dates the WhatsApp copy from the original.
- **Atomic groups:** RAW+JPEG, Live Photo pairs, XMP sidecars and edited variants move together or not at all.
- **Transactional journal:** every run is one transaction with infinite undo, crash-safe on NTFS, APFS, ext4, SMB and flaky SD cards.
- **Verified core:** the rename planner is formally verified to be injective, with no overwrites, no cycles and no partial states.
- **Reference repair:** Lightroom, digiKam and Capture One catalogs, and links in documents, get rewritten in the same transaction.

#### 4. Fully local
All inference runs on-device with small vision models. A family photo archive is the most private dataset people own, so nothing leaves the machine.

#### Twelve months
| Quarter | Deliverable |
|---|---|
| Q1 | Verified transactional rename core, content identity, atomic groups, and a benchmark: a large ground-truth corpus with metadata deliberately destroyed in realistic ways |
| Q2 | Metadata-only solver: clock-drift models, shutter-count ordering, timezone recovery, cross-device scene matching |
| Q3 | Physics and content evidence, and scan forensics |
| Q4 | Correction propagation, `explain`, catalog repair, calibration hardening |

#### How we would know it worked
- **Calibration:** 90% confidence intervals contain the true time 90% of the time. This is the metric that matters most, because a confidently wrong date is worse than no date.
- **Recovery:** on the corrupted benchmark, the median error should be minutes for digital photos with a wrong clock and within a year for undated scans.
- **Safety:** zero bytes lost across millions of fault-injected runs.

#### Where it could fail
Content-based dating is the unproven part: shadows, apparent age and object vintage may only give coarse bounds, and I have measured none of it. The design survives that, because weak evidence simply widens the interval. The clock-drift and shutter-count work in Q2 is the highest-certainty win and would already beat every existing tool on its own.

#### First step
Build the benchmark before the solver. Take a well-dated library, wreck its metadata the way real life does, and score existing tools against it. That number is the baseline everything else has to beat.

## Plain ask: "What would be the most ambitious way to improve this? What would you do?" + the input

There's no photo-renamer source in the working directory (only some `.json`/`.err` files), so this is a design answer rather than a review of your code.

The most ambitious version stops being a renamer and becomes **a trustworthy, reversible photo-library organiser**. Renaming is easy; the hard part is being right about the date and never losing anything.

1. **Date-resolution engine with provenance.** This is the piece I'd build first.
   - Resolve each file's date from a ranked chain of sources: EXIF `DateTimeOriginal` plus `OffsetTimeOriginal`, then QuickTime/XMP metadata for video, sidecars such as `.xmp` and Google Takeout JSON, dates in the filename (`IMG_20190704_...`, WhatsApp), and file mtime as the last resort.
   - Record which source won and a confidence level for every file.
   - Handle time zones properly: infer the zone from GPS when the offset is missing, and note that video timestamps are UTC while photo timestamps are local.
   - Add a camera clock fix, e.g. `--shift "Canon EOS R6:+7h"` for the trip where the camera was never reset.

2. **Plan, apply, undo.** Never rename directly.
   - `plan` writes a manifest of old path, new path, date source and confidence.
   - `apply` executes the manifest and journals each step, so a crash halfway through can resume.
   - `undo` reverses any past run.

3. **Treat related files as one unit.** RAW+JPEG pairs, Live Photo HEIC+MOV, burst sequences, sidecars and edited variants (`IMG_1234-edited.jpg`) are renamed together.

4. **Collisions and duplicates.**
   - Use content hashes to detect exact duplicates, and optionally perceptual hashes for near-duplicates such as resized or re-compressed copies.
   - Resolve name collisions deterministically with sub-second EXIF data or a sequence suffix.

5. **Templating and organising.** Support templates like `{date:%Y/%m}/{date:%Y-%m-%d_%H%M%S}_{camera}_{seq}{ext}`, so the tool also sorts files into folders.

6. **Review of low-confidence files.** Anything dated only by mtime, or with conflicting sources, goes to a review list. A small TUI can show the thumbnail, the candidate dates and the neighbouring photos for a one-key decision.

7. **Scale and platform hardening.**
   - Parallel metadata reads, with a cache keyed by size, mtime and hash so reruns over 200k files take seconds.
   - Watch mode for an import folder.
   - Windows long paths, case-insensitive collisions, cross-device moves and network drives handled properly.

8. **Test corpus.** A fixture set of awkward real-world files (each phone vendor, Takeout exports, WhatsApp-stripped EXIF, scanned photos, DST boundaries), with property tests asserting that `apply` followed by `undo` is the identity.

**Optional extras:** infer the date of a metadata-less photo from its neighbours by sequence number or visual similarity, and add reverse-geocoded place names to templates (`2019-07-04_Lisbon_001.jpg`).

**Order I'd build it in:** 1 and 2, then 3 and 4. Those four are what make people trust it with their only copy of their photos.

If you point me at the actual code, I can say which of these it is closest to and start on the date engine and the plan/undo journal.
