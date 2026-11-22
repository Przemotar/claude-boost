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

The working directory is empty, so I'm answering from the description alone, not from your code.

The most ambitious version stops being a renamer and becomes **a trustworthy photo-library organizer**: point it at a messy pile of photos from any source, and it produces a clean, deduplicated, correctly dated archive, with every change reversible.

What I'd build, in order:

1. **Journal and undo.** Every run starts as a dry-run plan, and applying it writes a journal so `undo` restores the exact prior state. Nothing else matters if people can't trust it with their only copy of their photos.

2. **A date-resolution engine.** This is the hard part and where most tools are weak. Each photo's date comes from a ranked chain of evidence, with a confidence level recorded for each result:
   - EXIF `DateTimeOriginal`, with sub-second and timezone offset tags.
   - Container metadata for video and HEIC/RAW formats.
   - Sidecar files, such as XMP and Google Takeout JSON.
   - Date patterns in the filename, such as `IMG_20190704_…` or WhatsApp names.
   - Inference from neighbours: a photo with no date that sits between two dated shots in the same sequence.
   - File modification time, as a last resort and flagged as low confidence.

3. **Timezone and clock-drift correction.** EXIF times are usually local time with no zone. I'd infer the zone from GPS when present, and detect a camera with a wrong clock by comparing it against phone photos from the same event, then offer a per-camera offset.

4. **Keep related files together.** RAW+JPEG pairs, Live Photo image and video pairs, burst sequences and sidecars are renamed as one unit, with collisions resolved deterministically.

5. **Content-hash deduplication.** Exact duplicates are detected by hash, and near-duplicates (resized or re-encoded copies) by perceptual hash. Running the tool twice on the same input changes nothing.

6. **Template language and folder layout.** Something like `{date:%Y/%m}/{date:%Y%m%d_%H%M%S}_{camera}{seq}`, plus an option to write the corrected date back into the EXIF so the fix survives outside the filename.

7. **Scale.** A parallel scan with a metadata cache, so 200,000 files on a network drive are fast on the second run, plus a watch mode for ingesting from SD cards or phone sync.

If I had to pick one thing, it's items 1 and 2 together: a date engine that explains why it chose each date, on top of a journal that makes every change reversible. The rest follows from those two.

I'd skip AI-generated descriptive names and a GUI. They look impressive in a demo, but they dilute the core promise of correct dates and no data loss.

If you share the code, I can tell you which of these your current structure already supports and start on the journal and date engine.
