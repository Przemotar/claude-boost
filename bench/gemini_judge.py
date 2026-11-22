"""A second-vendor judge for a benchmark run: Gemini 4 Neon reads the same pairs blind, with the same value and depth
criteria, through Google's Antigravity CLI (`agy`, logged in to a Google account).

    python bench/gemini_judge.py [--out bench/results]

One call per command and side order holds all 6 pairs of that command (2 orders x 3 commands = 6 calls). Readings go
to <out>/<command>/gemini-<order>.json and the tally to <out>/gemini-summary.md. A pair counts as won only when both
orders pick the same arm, as with the Claude judges.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import run as bench

MODEL = "gemini-4-neon-high"
ORDERS = ("cmd-first", "plain-first")


def material(subject: Path) -> str:
    text = (subject / "task.md").read_text(encoding="utf-8")
    files = subject / "files"
    if files.is_dir():
        text += "\n\nFiles the answers could read:\n" + "\n".join(
            f"--- {p.relative_to(files).as_posix()} ---\n{p.read_text(encoding='utf-8')[:6000]}"
            for p in sorted(files.rglob("*")) if p.is_file())
    return text


def packet(out: Path, command: str, order: str) -> tuple[str, list[str]]:
    keys = []
    parts = [
        "You are a blind judge. For each numbered pair below, compare Answer A and Answer B on two criteria and decide "
        "each separately.\n\n**Value.** " + bench.VALUE.format(intent=bench.INTENT[command]) + "\n\n**Depth.** "
        + bench.DEPTH.format(intent=bench.INTENT[command]) + "\n\nThere is no shell in this session; everything you "
        "need is in this file. For every pair, after your reasoning, write exactly one line:\n"
        "PAIR <n>: VALUE=<A|B|TIE> DEPTH=<A|B|TIE>\nYour final message must contain one such line per pair.\n"]
    n = 0
    for s in bench.subjects(command):
        for r in range(1, bench.REPS + 1):
            n += 1
            a = json.loads((out / command / s.name / f"cmd-r{r}.json").read_text(encoding="utf-8"))["result"]
            b = json.loads((out / command / s.name / f"plain-r{r}.json").read_text(encoding="utf-8"))["result"]
            left, right = (a, b) if order == "cmd-first" else (b, a)
            keys.append(f"{s.name}|{r}")
            parts.append(f"\n\n========== PAIR {n} ==========\n\n# Task\n\n{material(s)}\n\n# Answer A\n\n{left}"
                         f"\n\n# Answer B\n\n{right}")
    return "".join(parts), keys


def agy(prompt_file: Path, cwd: Path, conversation: str | None = None, text: str | None = None) -> dict:
    exe = shutil.which("agy")
    if not exe:
        raise SystemExit("agy (Antigravity CLI) not found on PATH")
    env = {k: v for k, v in os.environ.items() if k not in ("GEMINI_API_KEY", "GOOGLE_API_KEY")}
    instruction = text or f"Read {prompt_file.name} in the current folder and do exactly what it says."
    cmd = [exe, "--mode", "plan", "--sandbox", "--settings",
           json.dumps({"allowNonWorkspaceAccess": False, "enableTerminalSandbox": True}),
           "--model", MODEL, "--output-format", "json", "--print-timeout", "1800s"]
    if conversation:
        cmd += ["--conversation", conversation]
    cmd += ["-p", instruction]
    p = subprocess.run(cmd, cwd=str(cwd), env=env, capture_output=True, text=True, encoding="utf-8",
                       errors="replace", timeout=1900)
    try:
        return json.loads(p.stdout)
    except json.JSONDecodeError:
        return {"status": "ERROR", "response": "", "stderr": p.stderr[-2000:]}


def judge(out: Path, command: str, order: str) -> dict:
    dest = out / command / f"gemini-{order}.json"
    if dest.exists():
        return json.loads(dest.read_text(encoding="utf-8"))
    text, keys = packet(out, command, order)
    work = Path(tempfile.mkdtemp(prefix="boost-gemini-"))
    pf = work / "packet.md"
    pf.write_text(text, encoding="utf-8")
    try:
        data = agy(pf, work)
        for _ in range(3):
            # In plan mode agy may end a turn after announcing what it will read, or after a denied shell command;
            # continue the same conversation until the PAIR lines are there.
            if len(re.findall(r"PAIR\s*\d+\s*:", str(data.get("response", "")))) >= len(keys) or not data.get(
                    "conversation_id"):
                break
            data = agy(pf, work, data["conversation_id"],
                       "Continue: there is no shell. Read packet.md with your file-reading tool, judge every pair, "
                       "and end with one PAIR line per pair as asked.")
    finally:
        shutil.rmtree(work, ignore_errors=True)
    resp = str(data.get("response", ""))
    picks = {}
    for n, v, d in re.findall(r"PAIR\s*(\d+)\s*:\s*VALUE\s*=\s*(A|B|TIE)\s*DEPTH\s*=\s*(A|B|TIE)", resp, re.I):
        k = keys[int(n) - 1]
        conv = lambda x: {"A": "cmd" if order == "cmd-first" else "plain",
                          "B": "plain" if order == "cmd-first" else "cmd"}.get(x.upper(), "tie")
        picks[k] = {"value": conv(v), "depth": conv(d)}
    rec = {"order": order, "picks": picks, "usage": data.get("usage"), "status": data.get("status"),
           "response": resp[-4000:]}
    dest.write_text(json.dumps(rec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    return rec


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=str(bench.HERE / "results"))
    out = Path(ap.parse_args().out)
    lines = ["# Second-vendor judge: Gemini 4 Neon on the same pairs", "",
             f"Model {MODEL} through agy, blind, sides swapped across two calls per command.", "",
             "| Command | Value W-L-T | Depth W-L-T | Agrees with the Claude judges (decided pairs) |", "|---|---|---|---|"]
    for c in bench.COMMANDS:
        recs = {o: judge(out, c, o) for o in ORDERS}
        tally = {}
        agree = total = 0
        for crit in ("value", "depth"):
            w = l = t = 0
            for s in bench.subjects(c):
                for r in range(1, bench.REPS + 1):
                    k = f"{s.name}|{r}"
                    a = recs["cmd-first"]["picks"].get(k, {}).get(crit)
                    b = recs["plain-first"]["picks"].get(k, {}).get(crit)
                    res = a if a == b and a in ("cmd", "plain") else "split"
                    w += res == "cmd"; l += res == "plain"; t += res == "split"
                    claude = bench.pair_result(out, c, s, r, crit)
                    if res != "split" and claude != "split":
                        total += 1
                        agree += res == claude
            tally[crit] = f"{w}-{l}-{t}"
        lines.append(f"| {c} | {tally['value']} | {tally['depth']} | {agree} of {total} |")
    text = "\n".join(lines) + "\n"
    (out / "gemini-summary.md").write_text(text, encoding="utf-8", newline="\n")
    print(text)


if __name__ == "__main__":
    main()
