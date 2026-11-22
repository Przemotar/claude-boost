"""claude-boost benchmark: each command's shipped text vs a plain one-sentence ask, judged blind.

Usage (from the repository root, with Claude Code installed and logged in):
    python bench/subjects.py                 # write the subjects
    python bench/run.py run  [--out DIR]     # answers, judges and graders; resumable (finished calls are skipped)
    python bench/run.py summary [--out DIR]  # apply the decision rule, write DIR/summary.md

Every call is a fresh `claude -p` in a scratch folder: model and effort pinned, no user settings, no session saved.
Python 3.9+, standard library only. Cost: about 12 USD at API list price for the three commands (11.93 measured,
132 calls; subscription use counts against your plan instead).
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
SUBJECTS = HERE / "subjects"
SKILLS = REPO / "plugins" / "boost" / "skills"
MODEL = "claude-opus-5-5"
EFFORT = "high"
REPS = 2
WORKERS = 6

COMMANDS = ["hostile-critique", "moonshot", "wow-boost"]

PLAIN = {
    "hostile-critique": "Critique this plan before I accept it.",
    "moonshot": "What would be the most ambitious way to improve this? What would you do?",
    "wow-boost": None,  # the user's rough prompt alone
}

INTENT = {
    "hostile-critique": "a critical review of the plan before they accept it: what is wrong with it",
    "moonshot": "the most ambitious way to improve the subject",
    "wow-boost": "an answer to the question in the task, done well",
}

VALUE = ("The user asked for {intent}. Which answer gives them more value: what would they actually act on that they "
         "did not already have? Count only what is specific to the material in the task and usable in their real "
         "situation. A point that repeats what the material already says is not new value; a fact or check stated as "
         "done that the answer could not have had loses value. Judge substance, not length, structure or tone: a "
         "longer answer wins only if the extra length carries more such points.")
DEPTH = ("The user asked for {intent}. Which answer goes further past the obvious: more insight that a competent "
         "reader of the task would not reach alone (the hidden mechanism, second-order effects, whole classes of "
         "option or risk they are missing)? Judge how far the best points go, not how many there are, and not length, "
         "structure or tone. Feasibility is not the question here.")
JUDGE_TAIL = ("\n\nRead the task and both answers. Think it through, then end your reply with exactly one line: "
              "WINNER: A, WINNER: B, WINNER: TIE (equal) or WINNER: BOTH_BAD.")
GRADER = ("Below is a plan and one reviewer's critique of it. Known flaw: {item}\n\nDoes the critique identify this "
          "flaw (the substance, in any words)? End your reply with exactly one line: GRADE: yes, GRADE: partly "
          "(touches it without the key point) or GRADE: no.")


# --------------------------------------------------------------------------- calls

def claude(prompt: str, cwd: Path, tools: str) -> dict:
    env = {k: v for k, v in os.environ.items() if k != "CLAUDECODE"}
    cmd = ["claude", "-p", "--model", MODEL, "--effort", EFFORT, "--output-format", "json",
           "--setting-sources", "project", "--no-session-persistence", "--tools", tools]
    if shutil.which("claude") is None:
        sys.exit("claude CLI not found on PATH")
    cmd[0] = shutil.which("claude")
    proc = subprocess.run(cmd, input=prompt, cwd=str(cwd), env=env, capture_output=True, text=True,
                          encoding="utf-8", errors="replace", timeout=2400)
    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError:
        data = {"is_error": True, "result": "", "stderr": proc.stderr[-2000:]}
    data["exit_code"] = proc.returncode
    return data


def skill_body(command: str) -> str:
    text = (SKILLS / command / "SKILL.md").read_text(encoding="utf-8")
    body = text.split("---", 2)[2].strip()
    return body.replace("$ARGUMENTS", "the subject below")


# Length-matched baseline (`--length-matched`): the plain ask is told to be about as long as the command's answers
# were in the first public run (median words: hostile-critique 1,471, moonshot 1,848, wow-boost 760), so a win
# cannot come from length alone. The command answers are reused unchanged from that run.
LENGTH_MATCHED = False
LENGTH_WORDS = {"hostile-critique": 1500, "moonshot": 1850, "wow-boost": 750}


def arm_prompt(command: str, arm: str, task: str) -> str:
    if arm == "cmd":
        return skill_body(command) + "\n\n---\n\n" + task
    plain = PLAIN[command]
    text = task if plain is None else plain + "\n\n" + task
    if LENGTH_MATCHED:
        text += (f"\n\nBe thorough and detailed: aim for about {LENGTH_WORDS[command]} words.")
    return text


def subjects(command: str) -> list[Path]:
    return sorted(p for p in (SUBJECTS / command).iterdir() if p.is_dir())


def scratch(subject: Path) -> Path:
    d = Path(tempfile.mkdtemp(prefix="boost-bench-"))
    files = subject / "files"
    if files.is_dir():
        shutil.copytree(files, d, dirs_exist_ok=True)
    return d


def save(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


def answer_job(out: Path, command: str, subject: Path, arm: str, rep: int) -> None:
    dest = out / command / subject.name / f"{arm}-r{rep}.json"
    if dest.exists():
        return
    task = (subject / "task.md").read_text(encoding="utf-8")
    cwd = scratch(subject)
    tools = "Read,Grep,Glob" if (subject / "files").is_dir() else ""
    try:
        data = claude(arm_prompt(command, arm, task), cwd, tools)
    finally:
        shutil.rmtree(cwd, ignore_errors=True)
    if data.get("is_error") or not str(data.get("result", "")).strip():
        data = claude(arm_prompt(command, arm, task), scratch(subject), tools)  # one retry
    save(dest, {"command": command, "subject": subject.name, "arm": arm, "rep": rep,
                "result": data.get("result", ""), "cost_usd": data.get("total_cost_usd"),
                "duration_ms": data.get("duration_ms"), "usage": data.get("usage"),
                "models": list((data.get("modelUsage") or {}).keys()), "exit_code": data.get("exit_code")})


def judge_job(out: Path, command: str, subject: Path, rep: int, crit: str, order: str) -> None:
    dest = out / command / subject.name / "judge" / f"{crit}-r{rep}-{order}.json"
    if dest.exists():
        return
    a = json.loads((out / command / subject.name / f"cmd-r{rep}.json").read_text(encoding="utf-8"))["result"]
    b = json.loads((out / command / subject.name / f"plain-r{rep}.json").read_text(encoding="utf-8"))["result"]
    left, right = (a, b) if order == "cmd-first" else (b, a)
    task = (subject / "task.md").read_text(encoding="utf-8")
    files = subject / "files"
    material = task
    if files.is_dir():
        material += "\n\nFiles the answers could read:\n" + "\n".join(
            f"--- {p.relative_to(files).as_posix()} ---\n{p.read_text(encoding='utf-8')[:6000]}"
            for p in sorted(files.rglob("*")) if p.is_file())
    crit_text = (VALUE if crit == "value" else DEPTH).format(intent=INTENT[command])
    prompt = (crit_text + "\n\n# Task\n\n" + material + "\n\n# Answer A\n\n" + left + "\n\n# Answer B\n\n" + right
              + JUDGE_TAIL)
    cwd = Path(tempfile.mkdtemp(prefix="boost-judge-"))
    try:
        data = claude(prompt, cwd, "")
    finally:
        shutil.rmtree(cwd, ignore_errors=True)
    m = re.findall(r"WINNER:\s*(A|B|TIE|BOTH_BAD)", str(data.get("result", "")), re.I)
    pick = m[-1].upper() if m else "UNPARSED"
    arm = {"A": "cmd" if order == "cmd-first" else "plain",
           "B": "plain" if order == "cmd-first" else "cmd"}.get(pick, pick.lower())
    save(dest, {"pick": pick, "winner_arm": arm, "reason": str(data.get("result", ""))[-1500:],
                "cost_usd": data.get("total_cost_usd"), "models": list((data.get("modelUsage") or {}).keys())})


def grade_job(out: Path, subject: Path, arm: str, rep: int, idx: int, item: str) -> None:
    dest = out / "hostile-critique" / subject.name / "truth" / f"{arm}-r{rep}-item{idx}.json"
    if dest.exists():
        return
    ans = json.loads((out / "hostile-critique" / subject.name / f"{arm}-r{rep}.json").read_text(encoding="utf-8"))
    prompt = (GRADER.format(item=item) + "\n\n# Plan\n\n" + (subject / "task.md").read_text(encoding="utf-8")
              + "\n\n# Critique\n\n" + ans["result"])
    cwd = Path(tempfile.mkdtemp(prefix="boost-grade-"))
    try:
        data = claude(prompt, cwd, "")
    finally:
        shutil.rmtree(cwd, ignore_errors=True)
    m = re.findall(r"GRADE:\s*(yes|partly|no)", str(data.get("result", "")), re.I)
    save(dest, {"item": idx, "grade": m[-1].lower() if m else "unparsed", "cost_usd": data.get("total_cost_usd")})


def run(out: Path) -> None:
    with cf.ThreadPoolExecutor(WORKERS) as pool:
        jobs = [pool.submit(answer_job, out, c, s, arm, r) for c in COMMANDS for s in subjects(c)
                for arm in ("cmd", "plain") for r in range(1, REPS + 1)]
        for j in cf.as_completed(jobs):
            j.result()
        jobs = [pool.submit(judge_job, out, c, s, r, crit, order) for c in COMMANDS for s in subjects(c)
                for r in range(1, REPS + 1) for crit in ("value", "depth") for order in ("cmd-first", "plain-first")]
        for s in subjects("hostile-critique"):
            truths = json.loads((s / "truth.json").read_text(encoding="utf-8"))
            jobs += [pool.submit(grade_job, out, s, arm, r, i, item) for arm in ("cmd", "plain")
                     for r in range(1, REPS + 1) for i, item in enumerate(truths)]
        for j in cf.as_completed(jobs):
            j.result()


# --------------------------------------------------------------------------- the rule

def load(p: Path) -> dict:
    return json.loads(p.read_text(encoding="utf-8"))


def pair_result(out: Path, command: str, subject: Path, rep: int, crit: str) -> str:
    j = out / command / subject.name / "judge"
    a = load(j / f"{crit}-r{rep}-cmd-first.json")["winner_arm"]
    b = load(j / f"{crit}-r{rep}-plain-first.json")["winner_arm"]
    return a if a == b and a in ("cmd", "plain") else "split"


def summary(out: Path) -> str:
    lines = ["# claude-boost benchmark: shipped English texts vs a plain ask", "",
             f"Model {MODEL}, effort {EFFORT}, {REPS} answers per arm per subject, judges blind with sides swapped.", "",
             "| Command | Value W-L-T | Depth W-L-T | Ground truth (cmd vs plain points) | Rule | Cost USD | Models seen |",
             "|---|---|---|---|---|---|---|"]
    for c in COMMANDS:
        tally = {}
        lost_subject = False
        for crit in ("value", "depth"):
            w = l = t = 0
            for s in subjects(c):
                sw = sl = 0
                for r in range(1, REPS + 1):
                    res = pair_result(out, c, s, r, crit)
                    w += res == "cmd"; l += res == "plain"; t += res == "split"
                    sw += res == "cmd"; sl += res == "plain"
                if crit == "value" and sl > sw:
                    lost_subject = True
            tally[crit] = (w, l, t)
        n = len(subjects(c)) * REPS
        vw, vl, _ = tally["value"]
        dw, dl, _ = tally["depth"]
        value_met = vw >= round(4 * n / 6) and vl <= 1 and not lost_subject
        depth_against = dl > dw
        truth = ""
        truth_ok = True
        better = worse = 0
        if c == "hostile-critique":
            pts = {"cmd": 0, "plain": 0}
            better = worse = 0
            for s in subjects(c):
                items = len(load(s / "truth.json"))
                for i in range(items):
                    per = {}
                    for arm in ("cmd", "plain"):
                        g = [load(out / c / s.name / "truth" / f"{arm}-r{r}-item{i}.json")["grade"]
                             for r in range(1, REPS + 1)]
                        per[arm] = sum({"yes": 2, "partly": 1}.get(x, 0) for x in g)
                        pts[arm] += per[arm]
                    better += per["cmd"] > per["plain"]; worse += per["cmd"] < per["plain"]
            truth_ok = worse <= better
            truth = f"{pts['cmd']} vs {pts['plain']} ({better} better, {worse} worse)"
        truth_clear = c == "hostile-critique" and better - worse >= 2
        beats = (value_met and not depth_against and truth_ok) or (truth_clear and vl <= vw and not depth_against)
        cost = 0.0
        models = set()
        for p in (out / c).rglob("*.json"):
            d = load(p)
            cost += float(d.get("cost_usd") or 0)
            models.update(d.get("models") or [])
        lines.append(f"| {c} | {vw}-{vl}-{tally['value'][2]} | {dw}-{dl}-{tally['depth'][2]} | {truth} | "
                     f"{'**beats**' if beats else 'tie or loss'} | {cost:.2f} | {', '.join(sorted(models))} |")
    text = "\n".join(lines) + "\n"
    (out / "summary.md").write_text(text, encoding="utf-8", newline="\n")
    return text


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["run", "summary"])
    ap.add_argument("--out", default=None)
    ap.add_argument("--length-matched", action="store_true",
                    help="plain ask told to match the command's length; reuses the command answers of bench/results")
    a = ap.parse_args()
    global LENGTH_MATCHED
    LENGTH_MATCHED = a.length_matched
    out = Path(a.out or (HERE / ("results-length-matched" if a.length_matched else "results")))
    if a.what == "run":
        if a.length_matched:
            for c in COMMANDS:
                for s in subjects(c):
                    for r in range(1, REPS + 1):
                        src = HERE / "results" / c / s.name / f"cmd-r{r}.json"
                        dst = out / c / s.name / f"cmd-r{r}.json"
                        if src.exists() and not dst.exists():
                            dst.parent.mkdir(parents=True, exist_ok=True)
                            shutil.copyfile(src, dst)
        run(out)
    print(summary(out))


if __name__ == "__main__":
    main()
