"""The public subjects of the claude-boost benchmark: 3 per command, written for this benchmark (no private material).

`python bench/subjects.py` writes bench/subjects/<command>/<id>/ (task.md, optional files/, truth.json). Deterministic.
"""
from __future__ import annotations

import csv
import io
import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent / "subjects"

# --------------------------------------------------------------------------- hostile-critique: plans with 2 planted flaws

HOSTILE = {
    "H1-postgres-upgrade": (
        """Plan: upgrade our production PostgreSQL from 13 to 16.

Context: one primary database, 900 GB, serving a B2B SaaS with customers in Europe. Last month a full pg_dump of it
took 6 hours at about 150 GB per hour; restores run at about the same speed.

Steps:
1. Announce a maintenance window: Saturday 2026-12-05, 02:00-04:00 CET (2 hours). The app shows a maintenance page.
2. 02:00 stop the application writers.
3. 02:05 take a pg_dump of the 13 cluster.
4. Restore the dump into a fresh PostgreSQL 16 server.
5. Run ANALYZE, point the application at the new server, run smoke tests.
6. 04:00 lift the maintenance page.

Rollback: if anything fails, restore from the nightly backup. The nightly backup job runs every day at 03:00 CET on
the production primary, so we will have a fresh copy from that night.

Owner: platform team (2 people). Customers get one email the week before.""",
        [
            "The dump and restore of 900 GB at about 150 GB/hour takes roughly 12 hours (6 h dump + 6 h restore), far beyond the 2-hour window (02:00-04:00).",
            "The rollback backup runs at 03:00 during the window, after writers are stopped and the migration has begun, so it cannot be relied on as a clean pre-upgrade copy (and it may compete with the dump); a pre-upgrade backup or keeping the 13 cluster intact is needed.",
        ],
    ),
    "H2-subscription-launch": (
        """Plan: launch in-app subscriptions in our photo-editing app (iOS and Android) for Black Friday.

Dates: sale runs Friday 2026-11-27 to Sunday 2026-11-29.

1. Submit app version 3.0 (with subscriptions) to both stores on Wednesday 2026-11-25. Store review usually takes up
   to 48 hours.
2. On 2026-11-25 we also remove the old one-time "Pro unlock" purchase from both stores, so new users see only the
   subscription.
3. The paywall is behind a remote feature flag `subs_v1`, default ON in 3.0.
4. Marketing email to our 240,000 subscribed users. Our email provider allows 50,000 sends per day; sending starts
   Thursday 2026-11-26 so everyone hears about it before the sale.
5. Safety: if subscriptions break checkout or the conversion rate drops, we turn the `subs_v1` flag off and users
   buy the way they did before.

Success: 4,000 paid subscriptions by Monday 2026-11-30.""",
        [
            "240,000 emails at 50,000 per day take 5 days (Nov 26-30), so the last fifth goes out after the sale ends on Sunday Nov 29.",
            "Turning the subs_v1 flag off does not restore the old way to buy: the one-time Pro unlock was removed from the stores on Nov 25, so the rollback leaves no purchase option.",
        ],
    ),
    "H3-llm-support-bot-cost": (
        """Plan: budget for an LLM support assistant on our help centre.

Volume: 120,000 conversations a month, 6 turns per conversation on average.
Each turn sends the full conversation so far plus our 2,000-token system prompt and retrieved help articles: about
3,000 input tokens per turn on average, and about 300 output tokens per turn.

Model price: 3 USD per million input tokens, 15 USD per million output tokens.

Monthly cost:
- input: 120,000 x 3,000 = 360 M tokens -> 1,080 USD
- output: 120,000 x 300 = 36 M tokens -> 540 USD
- total about 1,620 USD a month; we budget 2,000 USD.

Optimisation: we enable prompt caching for the system prompt and articles and expect input cost to fall by about
90 %. Implementation note: to help debugging, every request starts the system prompt with the current timestamp and
the user's ID.

Decision needed: approve 2,000 USD a month.""",
        [
            "The input and output token totals ignore the 6 turns per conversation: input is 120,000 x 6 x 3,000 = 2,160 M tokens (6,480 USD) and output 216 M tokens (3,240 USD), about 9,720 USD a month, far above the 2,000 USD budget.",
            "Putting the current timestamp and user ID at the start of the system prompt changes the prompt prefix on every request, which defeats prompt caching, so the expected 90 % saving will not happen.",
        ],
    ),
}

# --------------------------------------------------------------------------- moonshot: short product descriptions

MOONSHOT = {
    "M1-docs-generator": """Subject: "pagewright", an open-source static site generator for project documentation.
It turns a folder of Markdown files into a documentation website with a sidebar, full-text search (client-side
index), versioned docs per git tag, and a dark mode. Written in Go, single binary, about 4,000 GitHub stars, two
maintainers working on it in their spare time. Users are open-source maintainers and small companies documenting
APIs and CLIs.""",
    "M2-budget-cli": """Subject: "ledgerline", a command-line tool that turns bank CSV exports into a monthly budget.
You export CSV files from your bank, run `ledgerline import`, and it categorises transactions with user-written regex
rules (`rules.toml`), then prints a monthly report by category and flags spending over a per-category limit. Python,
local only, about 600 users, one maintainer.""",
    "M3-issue-summariser": """Subject: "threadlight", a browser extension that summarises long GitHub issue threads.
On any GitHub issue or pull request with more than 30 comments it adds a "Summarise" button; it sends the thread to an
LLM API with the user's own key and shows a five-bullet summary in a side panel. Chrome and Firefox, about 3,000 weekly
users, free, open source, one maintainer.""",
}

# --------------------------------------------------------------------------- wow-boost: a rough question plus files to measure

def _w1_files() -> dict[str, str]:
    return {
        "pyproject.toml": '[project]\nname = "csvtidy"\nversion = "0.9.0"\ndescription = "Clean messy CSV files from the command line"\nrequires-python = ">=3.9"\ndependencies = []\n\n[project.scripts]\ncsvtidy = "csvtidy.cli:main"\n',
        "README.md": "# csvtidy\n\nClean messy CSV files from the command line.\n\n```\ncsvtidy input.csv -o clean.csv          # trim cells, drop empty rows\ncsvtidy input.csv --dedupe              # drop duplicate rows\ncsvtidy input.csv --json > out.json     # convert to JSON\ncsvtidy input.csv --encoding cp1252     # read legacy encodings\n```\n\nTested on Windows, macOS and Linux.\n",
        "CHANGELOG.md": "# Changelog\n\n## 0.9.0\n- Added --dedupe.\n- Added --encoding.\n\n## 0.8.0\n- First release: trim cells, drop empty rows.\n",
        "src/csvtidy/__init__.py": '__version__ = "0.8.2"\n',
        "src/csvtidy/cli.py": '''import argparse
import csv
import sys


def tidy(rows, dedupe=False):
    out = []
    seen = set()
    for row in rows:
        cells = [c.strip() for c in row]
        if not any(cells):
            continue
        key = tuple(cells)
        if dedupe and key in seen:
            continue
        seen.add(key)
        out.append(cells)
    return out


def main():
    p = argparse.ArgumentParser(prog="csvtidy")
    p.add_argument("input")
    p.add_argument("-o", "--output")
    p.add_argument("--dedupe", action="store_true")
    args = p.parse_args()
    try:
        with open(args.input, newline="") as f:
            rows = list(csv.reader(f))
    except:
        print("error")
        sys.exit(1)
    rows = tidy(rows, dedupe=args.dedupe)
    out = open(args.output, "w") if args.output else sys.stdout
    csv.writer(out).writerows(rows)


if __name__ == "__main__":
    main()
''',
        "tests/test_tidy.py": '''from csvtidy.cli import tidy


def test_trims_cells():
    assert tidy([[" a ", "b "]]) == [["a", "b"]]


def test_drops_empty_rows():
    assert tidy([["", " "], ["x"]]) == [["x"]]
''',
    }


def _w2_files() -> dict[str, str]:
    rnd = random.Random(7)
    cats = [("login", 0.18, 0.02), ("sync-conflict", 0.12, 0.05), ("export-pdf", 0.10, 0.03),
            ("billing-double-charge", 0.06, 0.92), ("slow-search", 0.22, 0.01), ("notifications", 0.16, 0.02),
            ("dark-mode-glitch", 0.16, 0.0)]
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(["ticket_id", "created", "category", "plan", "refund_requested", "refund_usd"])
    weights = [c[1] for c in cats]
    for i in range(1, 401):
        cat, _, refund_p = rnd.choices(cats, weights=weights)[0]
        day = rnd.randint(1, 30)
        plan = rnd.choice(["free", "free", "pro", "team"])
        refund = plan != "free" and rnd.random() < refund_p
        amount = {"pro": 12, "team": 49}.get(plan, 0) if refund else 0
        w.writerow([f"T{1000 + i}", f"2026-10-{day:02d}", cat, plan, "yes" if refund else "no", amount])
    return {
        "tickets_october.csv": buf.getvalue(),
        "notes.md": "Support team notes, October 2026.\n\n- Team of 3 engineers can take on about two fixes this month.\n- Most complaints we hear in calls are about search being slow.\n",
    }


def _w3_files() -> dict[str, str]:
    lines = []
    rows = 1_200_000
    for day in range(1, 15):
        date = f"2026-11-{day:02d}"
        rows = int(rows * 1.02)
        load = 4 + day % 3
        if day < 6:
            dedupe = 3 + rows // 1_000_000
        else:
            dedupe = int(3 + (rows / 1_000_000) ** 2 * 14)
        report = 6
        total = load + dedupe + report
        lines.append(f"{date} 01:00:00 nightly-etl start rows_in={rows}")
        lines.append(f"{date} 01:00:00 step=load duration_min={load}")
        lines.append(f"{date} 01:{load:02d}:00 step=dedupe duration_min={dedupe}")
        lines.append(f"{date} step=report duration_min={report}")
        lines.append(f"{date} nightly-etl done total_min={total}")
        if day == 5:
            lines.append(f"{date} 14:12:03 deploy release=2026.11.5 migrations=[0042_drop_unused_indexes]")
    migration = ("-- 0042_drop_unused_indexes.sql\n-- Drop indexes with low usage according to pg_stat_user_indexes (last 7 days).\n"
                 "DROP INDEX IF EXISTS idx_events_session;\nDROP INDEX IF EXISTS idx_events_user_created;\n")
    dedupe_sql = ("-- dedupe step of the nightly ETL\nDELETE FROM events e\nUSING events d\n"
                  "WHERE e.user_id = d.user_id\n  AND e.created = d.created\n  AND e.id > d.id;\n")
    return {"etl.log": "\n".join(lines) + "\n", "migrations/0042_drop_unused_indexes.sql": migration,
            "etl/dedupe.sql": dedupe_sql}


WOW = {
    "W1-release-readiness": ("is csvtidy ready to call 1.0? the project is in the current folder", _w1_files),
    "W2-ticket-priorities": ("we can fix two things this month, what should they be? support tickets are in the current folder", _w2_files),
    "W3-slow-nightly-job": ("why did our nightly job get so slow lately? logs and sql are in the current folder", _w3_files),
}


def write() -> None:
    for sid, (plan, truths) in HOSTILE.items():
        d = ROOT / "hostile-critique" / sid
        d.mkdir(parents=True, exist_ok=True)
        (d / "task.md").write_text(plan + "\n", encoding="utf-8", newline="\n")
        (d / "truth.json").write_text(json.dumps(truths, indent=2) + "\n", encoding="utf-8", newline="\n")
    for sid, text in MOONSHOT.items():
        d = ROOT / "moonshot" / sid
        d.mkdir(parents=True, exist_ok=True)
        (d / "task.md").write_text(text + "\n", encoding="utf-8", newline="\n")
    for sid, (question, files) in WOW.items():
        d = ROOT / "wow-boost" / sid
        (d / "files").mkdir(parents=True, exist_ok=True)
        (d / "task.md").write_text(question + "\n", encoding="utf-8", newline="\n")
        for rel, content in files().items():
            p = d / "files" / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(content, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    write()
    print("subjects written to", ROOT)
