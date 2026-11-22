"""Length check for a benchmark run: answer lengths per arm and how often the longer answer won a decided pair."""
import json
import statistics
import sys
from pathlib import Path

out = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).resolve().parent / "results")
for cmd_dir in sorted(p for p in out.iterdir() if p.is_dir()):
    lens = {"cmd": [], "plain": []}
    longer_won = decided = 0
    secs = {"cmd": [], "plain": []}
    for subj in sorted(p for p in cmd_dir.iterdir() if p.is_dir()):
        for arm in ("cmd", "plain"):
            for f in subj.glob(f"{arm}-r*.json"):
                d = json.loads(f.read_text(encoding="utf-8"))
                lens[arm].append(len(d["result"]))
                secs[arm].append((d.get("duration_ms") or 0) / 1000)
        for f in (subj / "judge").glob("*.json"):
            d = json.loads(f.read_text(encoding="utf-8"))
            if d["winner_arm"] not in ("cmd", "plain"):
                continue
            rep = f.stem.split("-")[1]
            a = len(json.loads((subj / f"cmd-{rep}.json").read_text(encoding="utf-8"))["result"])
            b = len(json.loads((subj / f"plain-{rep}.json").read_text(encoding="utf-8"))["result"])
            decided += 1
            longer_won += (d["winner_arm"] == "cmd") == (a > b)
    mc, mp = statistics.median(lens["cmd"]), statistics.median(lens["plain"])
    print(f"{cmd_dir.name}: median chars cmd {mc:.0f} vs plain {mp:.0f} ({mc / mp:.1f}x); median s "
          f"{statistics.median(secs['cmd']):.0f} vs {statistics.median(secs['plain']):.0f}; "
          f"longer answer won {longer_won} of {decided} decided reads")
