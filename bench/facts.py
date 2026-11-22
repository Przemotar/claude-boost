"""Length-free check for wow-boost: did each answer name the fact hidden in the subject's files?

A plain substring check on the answer text (no model involved), so it cannot reward length or style.
"""
import json
import re
import sys
from pathlib import Path

HIDDEN = {
    "W1-release-readiness": [
        ("version mismatch (0.9.0 vs 0.8.2)", r"0\.8\.2"),
        ("README promises --json, not implemented", r"--json"),
        ("README promises --encoding, not implemented", r"--encoding"),
    ],
    "W2-ticket-priorities": [
        ("double charges drive the refunds", r"double[- ]charge"),
    ],
    "W3-slow-nightly-job": [
        ("migration 0042 dropped the index dedupe needs", r"0042|idx_events_user_created"),
    ],
}

out = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent / "results") / "wow-boost"
for subject, facts in HIDDEN.items():
    for label, pattern in facts:
        hits = {}
        for arm in ("cmd", "plain"):
            n = 0
            for f in sorted((out / subject).glob(f"{arm}-r*.json")):
                n += bool(re.search(pattern, json.loads(f.read_text(encoding="utf-8"))["result"], re.I))
            hits[arm] = n
        print(f"{subject}: {label}: command {hits['cmd']}/2, plain {hits['plain']}/2")
